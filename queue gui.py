from tkinter import *
from tkinter import messagebox

class PriorityQueue:
    def __init__(self, capacity):
        self.queue = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) >= self.capacity

    def enqueue(self, item, priority):
        if self.is_full():
            return "Priority Queue is Full!"
        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])
        return f"{item} inserted with priority {priority}"

    def dequeue(self):
        if self.is_empty():
            return "Priority Queue is Empty!"
        item = self.queue.pop(0)
        return f"Dequeued: {item[0]}"

    def traverse(self):
        if self.is_empty():
            return "Priority Queue is Empty!"
        return "\n".join([f"{i} (Priority {p})" for i, p in self.queue])

    def ascending(self):
        if self.is_empty():
            return "Priority Queue is Empty!"
        return "\n".join([f"{i} (Priority {p})"
                          for i, p in sorted(self.queue, key=lambda x: x[1])])

    def descending(self):
        if self.is_empty():
            return "Priority Queue is Empty!"
        return "\n".join([f"{i} (Priority {p})"
                          for i, p in sorted(self.queue, key=lambda x: x[1], reverse=True)])


def create_queue():
    global pq
    try:
        cap = int(capacity_entry.get())
        pq = PriorityQueue(cap)
        messagebox.showinfo("Success", "Priority Queue Created")
    except:
        messagebox.showerror("Error", "Enter valid capacity")


def enqueue_item():
    try:
        item = item_entry.get()
        priority = int(priority_entry.get())
        output.delete(1.0, END)
        output.insert(END, pq.enqueue(item, priority))
    except:
        messagebox.showerror("Error", "Enter valid data")


def dequeue_item():
    output.delete(1.0, END)
    output.insert(END, pq.dequeue())


def traverse_queue():
    output.delete(1.0, END)
    output.insert(END, pq.traverse())


def check_empty():
    output.delete(1.0, END)
    output.insert(END, "Queue is Empty" if pq.is_empty() else "Queue is Not Empty")


def check_full():
    output.delete(1.0, END)
    output.insert(END, "Queue is Full" if pq.is_full() else "Queue is Not Full")


def ascending():
    output.delete(1.0, END)
    output.insert(END, pq.ascending())


def descending():
    output.delete(1.0, END)
    output.insert(END, pq.descending())


root = Tk()
root.title("Priority Queue GUI")
root.geometry("650x600")
root.configure(bg="lightblue")

Label(root, text="Priority Queue using Tkinter",
      font=("Arial", 18, "bold"),
      bg="lightblue").pack(pady=10)

Frame1 = Frame(root, bg="lightblue")
Frame1.pack()

Label(Frame1, text="Capacity:", bg="lightblue").grid(row=0, column=0)
capacity_entry = Entry(Frame1)
capacity_entry.grid(row=0, column=1)

Button(Frame1, text="Create Queue",
       command=create_queue,
       bg="green",
       fg="white").grid(row=0, column=2, padx=10)

Frame2 = Frame(root, bg="lightblue")
Frame2.pack(pady=10)

Label(Frame2, text="Item:", bg="lightblue").grid(row=0, column=0)
item_entry = Entry(Frame2)
item_entry.grid(row=0, column=1)

Label(Frame2, text="Priority:", bg="lightblue").grid(row=0, column=2)
priority_entry = Entry(Frame2)
priority_entry.grid(row=0, column=3)

Button(root, text="Enqueue", width=20, command=enqueue_item).pack(pady=3)
Button(root, text="Dequeue", width=20, command=dequeue_item).pack(pady=3)
Button(root, text="Traverse", width=20, command=traverse_queue).pack(pady=3)
Button(root, text="Check Empty", width=20, command=check_empty).pack(pady=3)
Button(root, text="Check Full", width=20, command=check_full).pack(pady=3)
Button(root, text="Ascending Order", width=20, command=ascending).pack(pady=3)
Button(root, text="Descending Order", width=20, command=descending).pack(pady=3)

output = Text(root, width=60, height=12, font=("Consolas", 11))
output.pack(pady=10)

root.mainloop()
