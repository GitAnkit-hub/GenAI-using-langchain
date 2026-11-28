from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()
# used to load and extract content from web pages(URLs)

# it uses BeautifulSoup under the hood to parse HTML and extarct visible text

# when to use: 
# works well on stattic pages

# SeleniumURLLoader -> for javascript loaded webpages

url = "https://docs.langchain.com/oss/python/langchain/overview"

# list of urls can be passed through a list
loader = WebBaseLoader(url)

docs = loader.load()

# print(len(docs))  # length is 01
# print(docs[0].page_content)


prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)

parser = StrOutputParser()

model = ChatOpenAI(model="gpt-6-luna")


chain = prompt | model | parser

print(chain.invoke({'question':'summarize the page content', 'text':docs[0].page_content}))