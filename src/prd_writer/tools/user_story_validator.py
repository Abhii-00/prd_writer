import re
from crewai.tools import BaseTool


class UserStoryValidator(BaseTool):
    name: str = "user_story_validator"
    description: str = (
        "Validates whether user stories follow the format: "
        "'As a [user], I want [goal], so that [reason]'."
    )

    def _run(self, user_stories: str) -> str:

        if not user_stories.strip():
            return "❌ No user stories provided."

        stories = []

        for line in user_stories.splitlines():

            line = line.strip()

            if not line:
                continue

            line = re.sub(r"^[-*•]\s*", "", line)

            line = re.sub(r"^\d+\.\s*", "", line)

            stories.append(line)

        pattern = re.compile(
            r"^As\s+a[n]?\s+.+?,\s*I\s+want\s+.+?,\s*so\s+that\s+.+\.?$",
            re.IGNORECASE
        )

        results = []
        valid_count = 0
        invalid_count = 0

        for story in stories:

            if pattern.match(story):
                results.append(f"✅ VALID: {story}")
                valid_count += 1

            else:
                results.append(f"❌ INVALID: {story}")
                invalid_count += 1

        results.append(
            f"\nSummary: {valid_count} VALID, "
            f"{invalid_count} INVALID."
        )

        return "\n".join(results)