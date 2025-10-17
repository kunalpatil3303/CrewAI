from crewai import Task
from tools import yt_tool
from agents import blog_researcher, blog_writer

## Reasearch Task

research_task = Task(
    description = "Identify the video topic {topic}. Get detailed information of the video from the channel",
    expected_output = "A comprehensive three paragraph long report based on the {topic} from the You tube channel",
    tools = [yt_tool],
    agent = blog_researcher
    )

write_task = Task(
    description = "Write a detailed blog on the topic {topic} based on the researched video content",
    expected_output = "A well structured blog post on the topic {topic} ready for publishing and create a blog for the content",
    tools = [yt_tool],
    agent = blog_writer,
    async_execution = False,
    output_file = "new_blog_post.md"
)