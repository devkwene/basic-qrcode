import qrcode
import qrcode.image.styles.colormasks as colormasks
import os
import datetime

OUTPUT_FOLDER = "generated"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def generate_basic_qr():
    text = input("\nEnter text/URL for QR code: ")

    if not text.strip():
        print("Error: Input cannot be empty.")
        return

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"qr_basic_{timestamp}.png"
    filepath = os.path.join(OUTPUT_FOLDER, filename)

    qr = qrcode.make(text)
    qr.save(filepath)

    print(f"\n✔ Basic QR Code saved at: {filepath}")


def generate_colored_qr():
    text = input("\nEnter text/URL for QR code: ")

    if not text.strip():
        print("Error: Input cannot be empty.")
        return

    fg = input("Enter QR color (default: black): ") or "black"
    bg = input("Enter background color (default: white): ") or "white"

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"qr_colored_{timestamp}.png"
    filepath = os.path.join(OUTPUT_FOLDER, filename)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(text)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color=fg,
        back_color=bg
    )
    img.save(filepath)

    print(f"\n🎨 Colored QR Code saved at: {filepath}")


def menu():
    while True:
        print("\n===== QR CODE GENERATOR =====")
        print("1. Generate Basic QR")
        print("2. Generate Colored QR")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            generate_basic_qr()
        elif choice == "2":
            generate_colored_qr()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    menu()

