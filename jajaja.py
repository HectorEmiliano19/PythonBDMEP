import cv2
import re
import pytesseract
from pathlib import Path

# ========== CONFIGURAÇÕES ========== #
# Configure o caminho do Tesseract (ajuste para seu sistema)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
TESSERACT_LANG = 'por'  # Idioma para OCR (português)


# ========== FUNÇÕES AUXILIARES ========== #
def preprocess_image(image_path, show_steps=False):
    """Pré-processa a imagem para melhorar a extração de texto"""
    try:
        img = cv2.imread(str(image_path))
        if img is None:
            raise ValueError(f"Não foi possível carregar a imagem: {image_path}")

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)
        _, thresh = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        denoised = cv2.medianBlur(thresh, 3)

        if show_steps:
            cv2.imshow('Original', img)
            cv2.imshow('Processada', denoised)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

        return denoised
    except Exception as e:
        print(f"Erro no pré-processamento: {e}")
        return None


def extract_list_from_image(image_path, lang='por'):
    """Extrai texto de uma imagem e retorna como lista"""
    try:
        processed_img = preprocess_image(image_path)
        if processed_img is None:
            return []

        custom_config = r'--oem 3 --psm 6'
        text = pytesseract.image_to_string(processed_img, config=custom_config, lang=lang)
        return [item.strip() for item in text.split('\n') if item.strip()]
    except Exception as e:
        print(f"Erro na extração de texto: {e}")
        return []


def process_extracted_list(item_list):
    """Processa e classifica os itens extraídos"""
    processed_data = []
    for item in item_list:
        # Identificação de padrões
        if re.match(r'\d{2}/\d{2}/\d{4}', item):  # Datas
            item_type = 'date'
        elif '@' in item and '.' in item:  # Emails
            item_type = 'email'
        elif item.replace(',', '').replace('.', '').isdigit():
            item_type = 'number'
            item = float(item.replace(',', '.')) if ',' in item else int(item)
        else:
            item_type = 'text'

        processed_data.append({
            'value': item,
            'type': item_type,
            'length': len(str(item))
        })
    return processed_data


# ========== FUNÇÃO PRINCIPAL ========== #
def main():
    """Função principal do programa"""
    try:
        # Caminho da imagem (substitua pelo seu caminho real)
        image_path = Path(r'C:\Users\hecto\OneDrive\Imagens\Capturas de tela\Captura de tela 2025-04-01 171617.png')

        # Verifica se o arquivo existe
        if not image_path.exists():
            print(f"Erro: Arquivo não encontrado - {image_path}")
            return

        # Processamento
        print("Processando imagem...")
        extracted_list = extract_list_from_image(image_path, lang=TESSERACT_LANG)

        if not extracted_list:
            print("Nenhum item foi extraído da imagem.")
            return

        processed_data = process_extracted_list(extracted_list)

        # Exibe resultados
        print("\n=== RESULTADOS ===")
        print("Itens extraídos:")
        for idx, item in enumerate(extracted_list, 1):
            print(f"{idx:>2}. {item}")

        print("\nDados processados:")
        for data in processed_data:
            print(f"• {data['value']:<30} | Tipo: {data['type']:<8} | Tamanho: {data['length']}")

    except Exception as e:
        print(f"Erro inesperado: {e}")


# ========== EXECUÇÃO ========== #
if __name__ == "__main__":
    main()