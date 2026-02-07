import tkinter as tk
from datetime import datetime
import zoneinfo

class Pulkstenis(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Globālais Pulkstenis")

        self.timezone = None

        main_pane = tk.PanedWindow(self, orient=tk.HORIZONTAL)
        main_pane.pack(fill=tk.BOTH, expand=1)

        left_pane = tk.PanedWindow(main_pane, orient=tk.VERTICAL)
        left_pane.pack(fill=tk.BOTH, expand=1)

        right_pane = tk.PanedWindow(main_pane, orient=tk.VERTICAL)
        right_pane.pack(fill=tk.BOTH, expand=1)

        main_pane.add(left_pane)
        main_pane.add(right_pane)

        self.search_box_var = tk.StringVar()
        self.search_box_var.trace_add("write", self.on_search)

        search_box = tk.Entry(left_pane, textvariable=self.search_box_var)
        left_pane.add(search_box)

        self.tz_listbox = tk.Listbox(left_pane)
        self.tz_listbox.bind('<<ListboxSelect>>', self.on_timezone_select)
        left_pane.add(self.tz_listbox)

        self.date_display = tk.Label(text="")
        self.time_display = tk.Label(text="")

        right_pane.add(self.date_display)
        right_pane.add(self.time_display)

        self.update_timezone_list()
        self.datetime_loop()
        self.mainloop()

    def on_search(self, *args):
        filter = self.search_box_var.get()
        self.update_timezone_list(filter)

    def on_timezone_select(self, e):
        w = e.widget
        try:
            index = int(w.curselection()[0])
        except IndexError:
            return
        value = w.get(index)
        self.timezone = zoneinfo.ZoneInfo(value)
        self.update_datetime_display()

    def update_timezone_list(self, filter = ""):
        timezones = list(zoneinfo.available_timezones())
        timezones.sort()
        self.tz_listbox.delete(0, len(timezones))
        for tz in timezones:
            if filter.lower() not in tz.lower().replace("_"," "):
                continue
            self.tz_listbox.insert(tk.END, tz)

    def datetime_loop(self):
        self.time_display.after(100, self.datetime_loop)
        self.update_datetime_display()

    def update_datetime_display(self):
        now = datetime.now(tz=self.timezone)

        date_string = now.strftime('%A, %B %Y')
        time_string = now.strftime('%H:%M:%S.') + now.strftime("%f")[:1]

        self.date_display.config(text=date_string)
        self.time_display.config(text=time_string)

if __name__ == "__main__":
    Pulkstenis()
