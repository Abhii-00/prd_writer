from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

from prd_writer.tools.user_story_validator import UserStoryValidator


@CrewBase
class PrdWriter():
    """PrdWriter crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def problem_framer(self) -> Agent:
        return Agent(
            config=self.agents_config['problem_framer'],
            tools=[UserStoryValidator()],
            verbose=True
        )

    @agent
    def solution_specifier(self) -> Agent:
        return Agent(
            config=self.agents_config['solution_specifier'],
            verbose=True
        )

    @agent
    def stakeholder_communicator(self) -> Agent:
        return Agent(
            config=self.agents_config['stakeholder_communicator'],
            verbose=True
        )

    @task
    def problem_framing_task(self) -> Task:
        # FIX: Removed output_file='prd.md' from individual tasks.
        # All 3 tasks were writing to the same prd.md independently,
        # meaning each task OVERWROTE the previous one's output.
        # Only the final assembled file in run() should be written to prd.md.
        # Keeping output_file here causes task 2 to erase task 1's output, etc.
        return Task(
            config=self.tasks_config['problem_framing_task'],
        )

    @task
    def solution_specification_task(self) -> Task:
        # FIX: Same as above — removed output_file to prevent overwrite.
        return Task(
            config=self.tasks_config['solution_specification_task'],
        )

    @task
    def stakeholder_communication_task(self) -> Task:
        # FIX: Same as above — removed output_file to prevent overwrite.
        # The final prd.md is assembled and written in main.py's run() function
        # after all 3 task outputs are collected and combined correctly.
        return Task(
            config=self.tasks_config['stakeholder_communication_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the PrdWriter crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )