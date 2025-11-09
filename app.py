import gi
from gi.repository import GLib
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw
from src import gtk_window, arg_parser, gpu_handler

gpu = gpu_handler.GPU(0)

class Videoclocker(Adw.Application):
    def __init__(self, gpu, **kwargs):
        super().__init__(**kwargs)
        self.gpu = gpu
        self.connect('activate', self.on_activate)

    def on_activate(self, app):
        self.win = gtk_window.MainWindow(gpu=self.gpu, application=app)
        self.win.present()

parser = arg_parser.ArgumentParser()
parser.parse(gpu)

app = Videoclocker(gpu=gpu, application_id="dev.haileyy.videoclocker")
app.run()