import pickle

def salvar(arq, restaurante):
    with open(f"{arq}.pkl", "wb") as arquivo:
        pickle.dump(restaurante, arquivo)


def carregar(arq):
    try:
        with open(f"{arq}.pkl", "rb") as arquivo:
            return pickle.load(arquivo)

    except FileNotFoundError:
        return None