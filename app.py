import streamlit as st

st.title("🎤 InterviewPrep AI")

if "step" not in st.session_state:
    st.session_state.step = 0

questions = [
    "Tell me about yourself.",
    "Why should we hire you?",
    "What are your strengths?"
]

if st.session_state.step < len(questions):

    st.subheader("Mock Interview")

    answer = st.text_area(
        questions[st.session_state.step]
    )

    if st.button("Submit Answer"):

        st.success("Feedback Generated")

        st.write("Communication: 8/10")
        st.write("Confidence: 7/10")
        st.write("Clarity: 9/10")

        st.write("### Suggestions")
        st.write("- Give more examples")
        st.write("- Keep answers concise")

        if st.button("Next Question"):
            st.session_state.step += 1
            st.rerun()

else:
    st.balloons()
    st.success("Interview Completed!")