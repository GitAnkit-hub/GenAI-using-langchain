from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings

from dotenv import load_dotenv

load_dotenv()
model = OpenAIEmbeddings(model="gpt-6-luna")

sample = """
Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass. The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.


Terrorism is a big danger to peace and safety. It causes harm to people and creates fear in cities and villages. When such attacks happen, they leave behind pain and sadness. To fight terrorism, we need strong laws, alert security forces, and support from people who care about peace and safety.
"""


# we need 3 chunks for this text
# recursive text splitter can gives us 2 chunks -> for 2 paragraphs -> but we want 03 chunks


# idea ?
# break the text into sentences 
# calculate the embeddings og sentence
# calculate the semantics b/w each embeddings
# if the distance b/w 2 embeddings is "standard_deviation" -> that is our breaking point
splitter = SemanticChunker(
    OpenAIEmbeddings(), breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=20
)

# breakpoint_threshold_amount=0.125
# A semantic distance greater than this threshold becomes a breakpoint.

'''
Therefore:
- Higher threshold → fewer breakpoints → generally fewer, larger chunks.
- Lower threshold → more breakpoints → generally more, smaller chunks.
'''
chunks = splitter.create_documents([sample])

print(len(chunks)) # 1
print(chunks[0].page_content)
print("\n")
print(chunks[1].page_content)
print("\n")
print(chunks[2].page_content)
