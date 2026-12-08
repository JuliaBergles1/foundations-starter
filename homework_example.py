
# Movie Watchlist

# Create an empty list to store the movie titles.
movie_watchlist = []

#Step 1: Create a function that asks user to input 6 movie titles and add them to the list

def movie_list():
    """Ask the user to enter six movies and add them to the watchlist."""
    # Ask for six movie titles and add each one to the watchlist
    movie_watchlist.append(input("Enter a movie: "))
    movie_watchlist.append(input("Enter a movie: "))
    movie_watchlist.append(input("Enter a movie: "))
    movie_watchlist.append(input("Enter a movie: "))
    movie_watchlist.append(input("Enter a movie: "))
    movie_watchlist.append(input("Enter a movie: "))
    
    # Display the completed watchlist
    print("Your watchlist:", movie_watchlist)
    

#Step 2: Create a function that asks the user to remove one movie from the watchlist

def remove_movie():
    """Ask the user which movie they have watched and remove it."""
# Ask which movie the user has watched
    watched = input("Which movie have you watched? ")
# Remove the watched movie from the list
    movie_watchlist.remove(watched)
# Display the updated watchlist
    print("Updated watchlist:", movie_watchlist)


#Step 3: Create a function to check if a movie is already in the watchlist 
def check_movie():
    """Check whether a movie entered by the user is in the watchlist."""
# Ask the user which movie they want to search for 
    search = input("Which movie would you like to search for? ")
 # Use 'in' to check whether the movie exists in the list
    if search in movie_watchlist:
        print(search, "is in your watchlist.")
    else:
        print(search, "is not in your watchlist.")



# Step 4: Create a function that only prints the first, third, and fourth movie from the watchlist

def print_movies():
    """Display the first, third, and fourth movies using list slicing."""
# Use slicing to select the first movie and the third and fourth movies
    selected_movies = movie_watchlist[0:1] + movie_watchlist[2:4]
    print("Selected movies:", selected_movies)


# Don't edit below this line

def main():
    """Calls the functions to run the movie program."""
# Display starting message
    print("Let's create a movie watchlist!")
# Call each function to run the different parts of the program
    movie_list()
    remove_movie()
    check_movie()
    print_movies()
# Display the ending message
    print("The End")


if __name__ == "__main__":
    main()
