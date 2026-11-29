from langchain_text_splitters import RecursiveCharacterTextSplitter


text = """
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what’s possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.
"""



splitter = RecursiveCharacterTextSplitter(
    chunk_size = 60,
    chunk_overlap = 0
)


chunk = splitter.split_text(text)

print(type(chunk))  # list
print(len(chunk))  # 1

print(type(chunk[0]))  # str

print(chunk[0])
print(len(chunk[0]))

# print(chunk[1])

for i in range(len(chunk)):
    print(chunk[i], len(chunk[i]))


#output
'''
<class 'list'>
9
<class 'str'>
Space exploration has led to incredible scientific
50
Space exploration has led to incredible scientific 50
discoveries. From landing on the Moon to exploring Mars, 56
humanity continues to push the boundaries of what’s 51
possible beyond our planet. 27
These missions have not only expanded our knowledge of the 58
universe but have also contributed to advancements in 53
technology here on Earth. Satellite communications, GPS, 56
and even certain medical imaging techniques trace their 55
roots back to innovations driven by space programs. 51

'''