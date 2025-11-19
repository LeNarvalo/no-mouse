import win32api
import win32con
import time

flush = win32api.GetAsyncKeyState(win32con.VK_RETURN)

coords = [None, None, None]

def leftClick():
    for coord in coords:
        if coord is not None:
            win32api.SetCursorPos(coord)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,coord[0],coord[1])
            time.sleep(.1)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,coord[0],coord[1])
            time.sleep(.1)

def vkNumpad():
    for i, vk in enumerate((win32con.VK_NUMPAD1, win32con.VK_NUMPAD2, win32con.VK_NUMPAD3)):
        if win32api.GetKeyState(vk) < 0:
            coords[i] = win32api.GetCursorPos()
            print(f'Coordonnées :', coords)
            break
        
while True:
    time.sleep(.1)
    if win32api.GetAsyncKeyState(win32con.VK_RETURN):
        leftClick()
    elif win32api.GetKeyState(win32con.VK_LBUTTON) < 0:
        vkNumpad()

