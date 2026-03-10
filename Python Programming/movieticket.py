#Movie Ticket Booking System
#Check showtimes, book tickets, select seats, and print confirmation.

class MovieTicket:
    movies = {
        "1": ("RRR", "10:00 AM"),
        "2": ("KGF", "1:00 PM"),
        "3": ("Salaar", "6:00 PM")
    }
    available_seats=[1,2,3,4,5,6,7,8,9,10]
    booked_seats=[]
    def show_movies(self):
        print("\nAvailable Movies:")
        for key, value in self.movies.items():
            print(key,".",value[0],"- Time:",value[1])
    def select_movie(self):
        choice=input("\nEnter Movie Number: ")
        return choice
    def book_seat(self, choice):
        if choice in self.movies:
            movie=self.movies[choice][0]
            time=self.movies[choice][1]
            print("\nAvailable Seats:", self.available_seats)
            seat=int(input("Select Seat Number: "))
            if seat in self.available_seats and seat not in self.booked_seats:
                self.booked_seats.append(seat)
                print("\nTicket Confirmation")
                print("Movie Name:", movie)
                print("Show Time:", time)
                print("Seat Number:", seat)
                print("Booking Status: Confirmed")
            else:
                print("Seat Not Available")
        else:
            print("Invalid Movie Choice")
ticket=MovieTicket()
ticket.show_movies()
choice=ticket.select_movie()
ticket.book_seat(choice)