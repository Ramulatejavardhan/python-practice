file=open("filehandlingrecap/newone.txt","r")
content=file.read()
print(content)
file.close()


with open("filehandlingrecap/newone.txt","r") as file1:
    content=file1.read()
    print(f"second way {content}")             
#in this approach we just no need to use close because of "with" it will done automatically.