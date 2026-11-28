from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(r"D:\Sem-05\GenAI-using-langchain\DocumentLoaders\Social_Network_Ads.csv")

# har row ke liye ek naya document banata hai

docs = loader.load()

print(len(docs))   # 400 is returned which is the number of rows in the file
print(docs[0].page_content)