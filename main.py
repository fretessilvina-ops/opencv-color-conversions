import cv2
import os
import sys

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def convert_and_save(img_path):
    img = cv2.imread(img_path)
    if img is None:
        print(f"Error: no pude leer la imagen {img_path}")
        return

    base = os.path.splitext(os.path.basename(img_path))[0]
    out_dir = os.path.join(os.path.dirname(img_path), "outputs")
    ensure_dir(out_dir)

    # BGR -> Gray
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_path = os.path.join(out_dir, f"{base}_gray.jpg")
    cv2.imwrite(gray_path, gray)

    # BGR -> HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hsv_path = os.path.join(out_dir, f"{base}_hsv.jpg")
    cv2.imwrite(hsv_path, hsv)

    # BGR -> Lab (CIE L*a*b*)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    lab_path = os.path.join(out_dir, f"{base}_lab.jpg")
    cv2.imwrite(lab_path, lab)

    print("Guardadas:", gray_path, hsv_path, lab_path)

    # Mostrar ventanas (para entornos con GUI)
    cv2.imshow("Original", img)
    cv2.imshow("Gray", gray)
    cv2.imshow("HSV", hsv)
    cv2.imshow("Lab", lab)
    print("Presiona cualquier tecla en la ventana de imagen para cerrar.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python main.py michi.jpg")
    else:
        convert_and_save(sys.argv[1])
