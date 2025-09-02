""" Movie Ticket Booking System
#Description:
 Book tickets for movies, track seat availability.
Classes:
Movie: title, time,total_seats
(another variable inside constructor: seats_available)
Customer: name, contact
Theatre: manages movies and bookings
#Concepts Covered: Real-time updates, availability logic, object composition.
"""
class Movie:
    def __init__(self, title, time, total_seats):
        self.title = title
        self.time = time
        self.total_seats = total_seats
        self.seats_available = total_seats 

    def book_seat(self, num_seats):
        if self.seats_available >= num_seats:
           self.seats_available -= num_seats
           return True
        return False
    
class customer:
    def __init__(self, name, contact):
        self.name = name
        self.contact = contact

class theater:
    def __init__(self):
        self.movies = []
        self.bookings = []

    def add_movie(self, movie):
        self.movies.append(movie)
        print(f"Movie added : {movie.title} at {movie.time}")

    def show_movies(self):
        if not self.movies:
            print("'No movies available")
        else:
            for idx,movie in enumerate(self.movies, start=1):
                print(idx)
                print(movie)

    def book_ticket(self, movie_index, customer, num_tickets):
        if movie_index < 1 or movie_index > len(self.movies):
            print("Invalid movie selection.")
            return

        selected_movie = self.movies[movie_index - 1]
        if selected_movie.book_seat(num_tickets):
            self.bookings.append((customer, selected_movie, num_tickets))
            print(f"Booking successful for {customer.name} - {num_tickets} ticket(s) for '{selected_movie.title}' at {selected_movie.time}.")
        else:
            print("Not enough seats available.")
    
    def show_bookings(self):
        if not self.bookings:
            print("No bookings yet.")
        else:
            print("All Bookings:")
            for customer, movie, tickets in self.bookings:
                print(f"{customer.name} booked {tickets} ticket(s) for '{movie.title}' at {movie.time}.")


#Add movies 
Theater = theater()
m1 = Movie("Inception", "6:00 PM", 50)
m2 =  Movie("Intterstellar", "9:00 PM", 40)

Theater.add_movie(m1)
Theater.add_movie(m2)

#display movies
Theater.show_movies()

#cust creation
cust1 = customer("Alice", 645077128)
cust2 = customer("Ecila", 646272822)

# Book tickets
Theater.book_ticket(1, cust1, 2)  # Book 2 seats for Inception
Theater.book_ticket(2, cust2, 5)  # Book 5 seats for Interstellar

# Display current bookings
Theater.show_bookings()

# Display updated movie list with remaining seats
print("\nUpdated Movie Availability:")
Theater.show_movies()





    

    

        
        
        