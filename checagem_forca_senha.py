import re
def verificar_forca_senha(senha):
	pontuacao = 0
	# comprimento
	if len(senha) >= 12:
		pontuacao += 1
	# maiúsculas e minúsculas
	if re.search(r"[A-Z]", senha) and re.search(r"[a-z]", senha):
		pontuacao += 1
	# números
	if re.search(r"\d", senha):   # corrigido: precisa do \d
		pontuacao += 1
	# caracteres especiais
	if re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha):
		pontuacao += 1
	# classificar
	if pontuacao <= 1:
		return "Fraca"
	elif pontuacao == 2:
		return "Média"
	else:
		return "Forte"
# pede a senha ao usuário
if __name__ == "__main__":
	pwd = input("Digite uma senha: ")
	print("Força:", verificar_forca_senha(pwd))