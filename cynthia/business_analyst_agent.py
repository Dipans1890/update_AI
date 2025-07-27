from shared.models import AgentMemory
from shared.cosmos_db_utils import save_agent_memory



class CynthiaBusinessAnalystAgent:
    def create_user_story(self, title, as_a, i_want, so_that, acceptance_criteria):
        print(f"Creating user story: {title} - {as_a}, {i_want}, {so_that}")

    def document_business_process(self, process_name, steps, description):
        print(f"Documenting business process: {process_name}")

    def gather_requirements(self, feature_name, stakeholders, questions):
        print(f"Gathering requirements for {feature_name}")

    def analyze_business_needs(self, feature_description):
        print(f"Analyzing business needs: {feature_description}")

    def create_acceptance_criteria(self, user_story_id):
        print(f"Creating acceptance criteria for user story {user_story_id}")

    def prioritize_requirements(self, requirements_list):
        print(f"Prioritizing requirements: {requirements_list}")

    def create_user_story(self, title, as_a, i_want, so_that, acceptance_criteria):
        print(f"Creating user story: {title} - {as_a}, {i_want}, {so_that}")

        # ✅ Save this as Agent Memory
        memory = AgentMemory(
            agent_id="cynthia_ba_001",
            memory_type="task",
            content={
                "user_story_title": title,
                "role": as_a,
                "goal": i_want,
                "reason": so_that,
                "acceptance_criteria": acceptance_criteria
            },
            project_id="PRJ123",
            tags=["user-story", "requirements"]
        )
        save_agent_memory(memory.__dict__)

if __name__ == "__main__":
    agent = CynthiaBusinessAnalystAgent()
    agent.create_user_story("Login Feature", "As a user", "I want to login", "So I can access my dashboard", ["Valid credentials", "Error for invalid login"])
