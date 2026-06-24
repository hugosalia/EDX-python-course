def main():
    file = input("What's the file name? ")
    file_low = file.strip().lower()
    if file_low.endswith(".gif"):
        print("image/gif")
    elif file_low.endswith(".jpg") or file.endswith(".jpeg"):
        print("image/jpeg")
    elif file_low.endswith(".png"):
        print("image/png")
    elif file_low.endswith(".pdf"):
        print("application/pdf")
    elif file_low.endswith(".txt"):
        print("text/plain")
    elif file_low.endswith(".zip"):
        print("application/zip")
    else:
        print("application/octet-stream")
            
main()