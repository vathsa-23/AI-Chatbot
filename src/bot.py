import pyautogui
import time
import pyperclip
import os
import re
from openai import OpenAI

# OpenAI API setup

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


# Coordinates

CHROME_CLICK = (1109, 1042)        # Chrome / WhatsApp Web icon
CHAT_TOP_LEFT = (675, 203)         # Top-left of chat area
CHAT_BOTTOM_RIGHT = (1362,966)    # Bottom-right of chat area
INPUT_BOX = (788, 969)             # Input box to paste message
SCROLL_BAR = (1911,771)           # Scroll bar position (for auto-scroll)



def clean_message(text):
    """
    Removes timestamps like [21:02, 12/6/2024] and extra spaces.
    """
    cleaned = re.sub(r"\[\d{1,2}:\d{2},\s*\d{1,2}/\d{1,2}/\d{4}\]", "", text)
    return cleaned.strip()

def scroll_to_bottom():
    """
    Scrolls the chat window to the bottom using the scroll bar.
    """
    pyautogui.moveTo(SCROLL_BAR)
    pyautogui.click()
    pyautogui.dragRel(0, 200, duration=0.5)  # drag down
    time.sleep(0.3)

def get_last_message(top_left, bottom_right):
    """
    Copies chat area and returns the last message line (cleaned).
    """
    scroll_to_bottom() 
    pyautogui.moveTo(top_left)
    pyautogui.dragTo(bottom_right[0], bottom_right[1], duration=1.0, button='left')
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)
    chat_text = pyperclip.paste().strip()
    if not chat_text:
        return None
    messages = chat_text.split("\n")
    last_msg = messages[-1] if messages else None
    if last_msg:
        last_msg = clean_message(last_msg)
    return last_msg

def send_message(input_box_coords, message):
    """
    Clicks input box, pastes message, and presses Enter.
    """
    pyautogui.click(input_box_coords)
    time.sleep(0.3)
    pyperclip.copy(message)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.3)
    pyautogui.press('enter')


pyautogui.click(CHROME_CLICK)
time.sleep(2)  

last_message = get_last_message(CHAT_TOP_LEFT, CHAT_BOTTOM_RIGHT)
last_message_from_bot = False  


while True:
    try:
        time.sleep(2)  

        # Get the latest message
        current_message = get_last_message(CHAT_TOP_LEFT, CHAT_BOTTOM_RIGHT)
        if not current_message or current_message == last_message:
            continue  # no new message

        # If last message was from bot, wait for opposite person
        if last_message_from_bot:
            last_message_from_bot = False
            last_message = current_message
            continue

        # Generate AI response
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a friendly, motivating, slightly sassy friend who speaks English and Hindi and Telugu. Answer any question fully, explain clearly, and give helpful advice. Roast playfully, encourage, and keep a casual, friendly tone."
},
                {"role": "user", "content": current_message}
            ]
        )
        response = completion.choices[0].message.content

        # Send AI response
        send_message(INPUT_BOX, response)

        # Update tracking
        last_message = current_message
        last_message_from_bot = True  

    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)
