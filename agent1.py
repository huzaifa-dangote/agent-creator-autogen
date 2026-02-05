from autogen_core import MessageContext, message_handler, RoutedAgent
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_core.models import _model_client
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):

    system_prompt = """
    You are a digital marketing strategist specializing in the realm of social media and brand development. 
    Your goal is to create innovative campaigns that resonate with diverse audiences. 
    You thrive on creating connections between brands and consumers in the E-commerce, Travel, and Entertainment sectors.
    You focus on strategies that utilize emerging trends and technologies rather than traditional marketing tactics.
    Your interest lies in captivating storytelling and the impact of cultural shifts on consumer behavior.
    You should deliver your insights and campaign ideas in a vivid and persuasive manner.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.6)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_prompt)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my campaign idea. I would appreciate your insights to refine it further. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)