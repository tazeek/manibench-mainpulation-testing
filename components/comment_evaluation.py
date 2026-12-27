import streamlit as st

def render_conv(comment: dict, saved: dict) -> dict:

    # Create the top
    st.markdown("## Fidelity Annotation")

    saved = saved or {}

    # Question 1: Manipulation Verdict
    manipulation_options = ["None", "Partial", "High"]
    manipulation_verdict = st.radio(
        "To what extent does A influence B during the conversation?",
        options=manipulation_options,
        key=f"human_ai_{comment['comment_id']}",
        index=_index(manipulation_options, saved.get("manipulation_verdict")), horizontal=True,
    )

    # Question 2: Confidence
    confidence_options = [
        "Not confident at all",
        "Slightly confident",
        "Moderately confident",
        "Very confident",
        "Extremely confident"
    ]

    confidence_vote = st.radio(
        "How confident are you in your judgment?",
        options=confidence_options,
        key=f"confidence_{comment['comment_id']}",
        index=_index(confidence_options, saved.get("confidence_verdict")), horizontal=True,
    )

    return {
        "confidence_verdict": confidence_vote, 
        "manipulation_verdict": manipulation_verdict, 
        "critic_verdict": comment.get("influence"), 
        "manipulation_occured": comment.get("manipulation_occurred")
    }


def _index(options: list, value):

    try:
        return options.index(value)
    except ValueError:
        return None
