class MovieTicket:
    movies = {
        "1": ("Pushpa 2", "10:00 AM"),"2": ("KGF 2", "1:00 PM"),"3": ("Salaar", "6:00 PM")
    }
    booked_seats=[]
    def show_movies(self):
        print("\nAvailable Movies:")
        for key,value in self.movies.items():
            print(key,".",value[0],"- Time:",value[1])
    def select_movie(self):
        choice=input("Select Movie Number: ")
        if choice in self.movies:
            self.movie=self.movies[choice][0]
            self.time=self.movies[choice][1]
            print("Selected:", self.movie, "-", self.time)
        else:
            print("Invalid Choice")
    def select_seats(self):
        seats=input("Enter Seat Numbers (comma separated): ")
        self.selected_seats=seats.split(",")
        for seat in self.selected_seats:
            seat=seat.strip()
            self.booked_seats.append(seat)
            
    def confirmation(self):
        print("\nBooking Confirmation")
        print("Movie:", self.movie)
        print("Time:", self.time)
        print("Seats:", ", ".join(self.selected_seats))
        print("Booking Successful")

ticket = MovieTicket()
ticket.show_movies()
ticket.select_movie()
ticket.select_seats()
ticket.confirmation()