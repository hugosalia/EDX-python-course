SHOWS = [
    "rei Leão"   ,
         "O Estranho Mundo de jack",
    "Senhor dOs Anéis"   
    ]

def main():
    cleaned_shows = []
    for show in SHOWS:
    # .capitalize() only the first letter. .title the first letter of every word.
        
        print(show.title().strip())
        cleaned_shows.append(show.title().strip())

    print(', '.join(cleaned_shows))

main()