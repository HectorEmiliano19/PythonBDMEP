test_image = 'teste.png'
if Path(test_image).exists():
    print(extract_list_from_image(test_image))
else:
    print(f"Crie uma imagem {test_image} para testar primeiro")