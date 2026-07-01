import customtkinter as ctk

# Import Login Window
from login import LoginWindow


def main():
    # -----------------------------
    # Application Theme
    # -----------------------------
    ctk.set_appearance_mode("Dark")      # Options: "Dark", "Light", "System"
    ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

    # -----------------------------
    # Create Main Window
    # -----------------------------
    root = ctk.CTk()

    # Launch Login Screen
    LoginWindow(root)

    # Run Application
    root.mainloop()


if __name__ == "__main__":
    main()