
import streamlit as st

st.set_page_config(
    page_title="Ring Stack Puzzle",
    page_icon="💍",
    layout="centered"
)

st.title("💍 Ring Stack Puzzle")
st.write("Move all rings from Pole A to Pole C!")
st.caption("Rule: A larger ring cannot be placed on a smaller ring.")

# Game setup
if "started" not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:
    ring_count = st.slider("Choose number of rings", 3, 6, 3)

    if st.button("Start Game"):
        st.session_state.poles = {
            "A": list(range(ring_count, 0, -1)),
            "B": [],
            "C": []
        }
        st.session_state.moves = 0
        st.session_state.ring_count = ring_count
        st.session_state.selected = "A"
        st.session_state.started = True
        st.rerun()

if st.session_state.started:

    poles = st.session_state.poles

    # Display move count
    st.metric("Total Moves", st.session_state.moves)

    # Display poles
    cols = st.columns(3)

    for col, pole in zip(cols, ["A", "B", "C"]):
        with col:
            st.subheader(f"Pole {pole}")

            if poles[pole]:
                for ring in reversed(poles[pole]):
                    st.markdown(
                        f"<div style='background:#4B9CD3;"
                        f"width:{ring * 22 + 30}px;"
                        f"margin:5px auto;"
                        f"padding:8px;"
                        f"text-align:center;"
                        f"border-radius:12px;"
                        f"color:white;font-weight:bold;'>"
                        f"{ring}</div>",
                        unsafe_allow_html=True
                    )
            else:
                st.caption("Empty")

    st.divider()

    # Select source and destination
    source = st.selectbox(
        "Move ring from",
        ["A", "B", "C"]
    )

    destination = st.selectbox(
        "Move ring to",
        ["A", "B", "C"]
    )

    if st.button("Move Ring"):
        if source == destination:
            st.warning("Choose two different poles.")

        elif not poles[source]:
            st.warning("This pole is empty!")

        elif (
            poles[destination]
            and poles[source][-1] > poles[destination][-1]
        ):
            st.error("Invalid move! Larger ring cannot go on smaller ring.")

        else:
            ring = poles[source].pop()
            poles[destination].append(ring)
            st.session_state.moves += 1
            st.rerun()

    # Hint using recursive Hanoi solution
    def hanoi(n, source, auxiliary, destination):
        if n == 1:
            return [(source, destination)]

        return (
            hanoi(n - 1, source, destination, auxiliary)
            + [(source, destination)]
            + hanoi(n - 1, auxiliary, source, destination)
        )

    solution = hanoi(
        st.session_state.ring_count,
        "A", "B", "C"
    )

    if st.button("💡 Get Hint"):
        if st.session_state.moves < len(solution):
            next_move = solution[st.session_state.moves]
            st.info(
                f"Suggested move: Pole {next_move[0]} "
                f"→ Pole {next_move[1]}"
            )
        else:
            st.success("You have completed the puzzle!")

    # Win condition
    if (len(poles["C"]) == st.session_state.ring_count):
        st.balloons()
        st.success(
            f"🎉 Puzzle Solved in {st.session_state.moves} moves!"
        )

        if st.button("Play Again"):
            st.session_state.started = False
            st.rerun()

    if st.button("Restart Game"):
        st.session_state.started = False
        st.rerun()