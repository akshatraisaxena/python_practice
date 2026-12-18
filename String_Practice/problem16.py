# Exercise 16. Extract File Extension
# # Practice Problem: Given a filename as a string, extract only the file extension (e.g., .png or .pdf).
# Exercise Purpose: This exercise teaches String Parsing. In software development, you need to validate file types
# before processing uploads. It helps you practice finding the last occurrence of a character (the dot) to handle files 
# with multiple dots correctly (like archive.tar.gz).
file_name = "report_final_v2.pdf"
res = file_name.split(".")
print(res[-1])
res2 = file_name.rfind(".")
print(res2)
print(file_name[res2+1:])