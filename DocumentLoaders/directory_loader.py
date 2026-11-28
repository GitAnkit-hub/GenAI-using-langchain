from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

# loader = DirectoryLoader(
#     path = r"D:\Sem-05\GenAI-using-langchain\DocumentLoaders\books",
#     glob = '*.pdf',
#     loader_cls=PyPDFLoader
# )

# docs = loader.load()   # reads the file from d


# print(type(docs))  # list only
# print(len(docs))   # adds total pages of the pdf files

# print(docs[100].page_content)
# print(docs[0].metadata)





# another way
# using PyPDFDirectoryLoader

from langchain_community.document_loaders import PyPDFDirectoryLoader
loader = PyPDFDirectoryLoader(r"D:\Sem-05\GenAI-using-langchain\DocumentLoaders\books")

# docs = loader.load()

# print(docs[192].page_content)



# load vs lazy load

# bahut sare document hai toh use -> lazy loading
#lazy load -> loads one page at a time
# load -> loads all the pages at the instant
lazy_docs = loader.lazy_load()
# print(type(lazy_docs))  # <class 'list_iterator'>
for doc in lazy_docs:
    print(doc.metadata)




# Observation: 
# 1. this process is taking time when we are having only 3 pdfs
# 2. Pdfs are loaded into the our RAM but what if we have 100s of pdf? how to resolve that