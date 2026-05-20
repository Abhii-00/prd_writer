import streamlit as st
from main import run
# NOTE: No functional changes made to this file.
# All PRD content and quality issues were upstream (agents.yaml, tasks.yaml,
# crew.py, user_story_validator.py, main.py). The Streamlit frontend correctly
# calls run(), displays markdown, and provides a download button.
# It will automatically benefit from all upstream fixes without modification.


def main():
    st.set_page_config(
        page_title="AI PRD Writer",
        page_icon="📝",
        layout="wide"
    )

    st.title("📝 AI Product Requirements Document Writer")

    st.markdown(
        """
        Generate a complete Product Requirements Document (PRD)
        from a plain-language product or feature idea.
        """
    )

    # Sidebar
    st.sidebar.header("Product Input")

    product_idea = st.sidebar.text_area(
        "Describe your product idea",
        placeholder="""
Example:
A mobile app that helps students track assignments,
receive reminders, and collaborate on group projects.
""",
        height=250
    )

    generate_button = st.sidebar.button("Generate PRD")

    # Main Generation Logic
    if generate_button:

        if not product_idea.strip():
            st.sidebar.error("Please enter a product idea.")
            return

        with st.spinner("Generating Product Requirements Document..."):

            try:
                final_prd = run(product_idea)

                st.success("PRD Generated Successfully!")

                # Display PRD
                st.markdown("## Generated PRD")
                st.markdown(final_prd)

                # Download Button
                st.download_button(
                    label="📥 Download prd.md",
                    data=final_prd,
                    file_name="prd.md",
                    mime="text/markdown"
                )

            except Exception as e:
                st.error(f"Error: {str(e)}")


if __name__ == "__main__":
    main()