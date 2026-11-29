from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader('dl-curriculum.pdf')
docs = loader.load()

text = """
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what’s possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.
"""


splitter = CharacterTextSplitter(
    chunk_size = 60,
    chunk_overlap = 0,
    separator = ''
)

# res = splitter.split_documents(docs)
res = splitter.split_text(text)

print(type(res))  # <class 'list'>

print(len(res))   # 98 this means 98 items and each of size 200 characters -> total 200 * 98 charavters
print(res[0])
# print(len(res[0]))  # should be 200


for i in range(len(res)):
    print(res[i], len(res[i]))



#output
'''
<class 'list'>
8
Space exploration has led to incredible scientific discover
Space exploration has led to incredible scientific discover 59
ies. From landing on the Moon to exploring Mars, humanity co 60
ntinues to push the boundaries of what’s possible beyond our 60
planet.

These missions have not only expanded our knowledg 59
e of the universe but have also contributed to advancements 59
in technology here on Earth. Satellite communications, GPS, 59
and even certain medical imaging techniques trace their root 60
s back to innovations driven by space programs. 47

'''