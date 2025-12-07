import threading
import time
import random
from queue import Queue


class Order:
    def __init__(self, order_id, process_time):
        self.order_id = order_id
        self.process_time = process_time
        self.status = "Pending"


class Worker(threading.Thread):
    def __init__(self, worker_id, order_queue, semaphore, status_dict, lock):
        super().__init__()
        self.worker_id = worker_id
        self.order_queue = order_queue
        self.semaphore = semaphore
        self.status_dict = status_dict
        self.lock = lock

    def run(self):
        while True:
            try:
                order = self.order_queue.get_nowait()
            except Exception:
                break
            with self.semaphore:
                with self.lock:
                    self.status_dict[order.order_id] = "Processing"
                    print(f"Работник {self.worker_id} обрабатывает заказ {order.order_id}")

                time.sleep(order.process_time)
                with self.lock:
                    self.status_dict[order.order_id] = "Completed"
                    print(f"Работник {self.worker_id} завершил заказ {order.order_id}")
            self.order_queue.task_done()


def main_orders():
    print("\n=== Задание 1: Обработка заказов (threading) ===")
    num_orders = 10
    orders = [Order(i+1, random.uniform(0.5, 1.5)) for i in range(num_orders)]

    order_queue = Queue()
    for order in orders:
        order_queue.put(order)

    max_workers = 3
    semaphore = threading.Semaphore(max_workers)
    lock = threading.Lock()
    status_dict = {}

    threads = []
    for i in range(5):
        t = Worker(i+1, order_queue, semaphore, status_dict, lock)
        threads.append(t)
        t.start()


    for t in threads:
        t.join()

    print("Все заказы обработаны.")
    print("Статусы заказов:", status_dict)


if __name__ == "__main__":
    pass
