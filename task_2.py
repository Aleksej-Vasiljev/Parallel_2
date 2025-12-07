import threading
import random
import time


class Session:
    def __init__(self, session_id, total_seats):
        self.session_id = session_id
        self.total_seats = total_seats
        self.available_seats = total_seats
        self.lock = threading.Lock()

    def book_seat(self, num_seats):
        with self.lock:
            if self.available_seats >= num_seats:
                self.available_seats -= num_seats
                print(f"Забронировано {num_seats} мест в сеансе {self.session_id}. Осталось: {self.available_seats}")
                return True
            else:
                print(f"Невозможно забронировать {num_seats} мест в сеансе {self.session_id}. Осталось: {self.available_seats}")
                return False


class Cinema:
    def __init__(self):
        self.sessions = {}
        self.lock = threading.Lock()

    def add_session(self, session_id, total_seats):
        with self.lock:
            self.sessions[session_id] = Session(session_id, total_seats)

    def book(self, session_id, num_seats):
        session = self.sessions.get(session_id)
        if session:
            return session.book_seat(num_seats)
        return False


def customer_booking(cinema, session_id, num_seats, semaphore, customer_id):
    with semaphore:
        print(f"Клиент {customer_id} пытается забронировать {num_seats} мест...")
        success = cinema.book(session_id, num_seats)
        if not success:
            print(f"Клиент {customer_id} не смог забронировать {num_seats} мест.")
        time.sleep(random.uniform(0.1, 0.3))  # имитация обработки


def main_cinema():
    print("\n=== Задание 2: Система бронирования билетов (I/O-bound, threading) ===")
    cinema = Cinema()
    cinema.add_session("Film_A_19:00", 5)  # всего 5 мест

    max_concurrent_bookings = 2
    semaphore = threading.Semaphore(max_concurrent_bookings)

    threads = []
    for i in range(7):
        num_seats = random.randint(1, 3)
        t = threading.Thread(target=customer_booking, args=(cinema, "Film_A_19:00", num_seats, semaphore, i+1))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Бронирование завершено.")

if __name__ == "__main__":
    pass
