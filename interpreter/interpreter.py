nomearquivo = input("Digite o nome do arquivo: ")

nomearquivo = nomearquivo.strip().lower()

if nomearquivo.endswith((".gif")) == True:
    print("image/gif")
elif nomearquivo.endswith(".jpg") == True:
    print("image/jpeg")
elif nomearquivo.endswith(".jpeg") == True:
    print("image/jpeg")
elif nomearquivo.endswith(".png") == True:
    print("image/png")
elif nomearquivo.endswith(".pdf") == True:
    print("application/pdf")
elif nomearquivo.endswith(".txt") == True:
    print("text/plain")
elif nomearquivo.endswith(".zip") == True:
    print("application/zip")
else:
    print("application/octet-stream")


