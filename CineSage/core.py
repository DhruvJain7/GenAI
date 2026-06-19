from dotenv import load_dotenv

load_dotenv()

from typing import List, Optional

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from pydantic import BaseModel


class Movie(BaseModel):
    title: str
    release_yr: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)
model = ChatMistralAI(model="mistral-small-2506")

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
        Extract movie information from the movie description
        {format_instructions}
        """,
        ),
        (
            "human",
            """
        {movie_description}
        """,
        ),
    ]
)
para = input("Give your movie description?")
final_prompt = prompt.invoke(
    {"movie_description": para, "format_instructions": parser.get_format_instructions()}
)
response = model.invoke(final_prompt)

print(response.content)
