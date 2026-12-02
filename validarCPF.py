import re

def validar_cpf(cpf: str):
    """
    Valida um CPF brasileiro.
    Retorna o CPF formatado (ex: '000.000.000-00') se for válido, ou None se for inválido.
    """
    if not cpf or not isinstance(cpf, str):
        return None

    # Remove qualquer caractere que não seja dígito
    digitos = re.sub(r"\D", "", cpf)

    # CPF precisa ter exatamente 11 dígitos
    if len(digitos) != 11:
        return None

    # Rejeita CPFs com todos os dígitos iguais (ex: 111.111.111-11)
    if digitos == digitos[0] * 11:
        return None

    # Cálculo do primeiro dígito verificador
    soma = sum(int(digitos[i]) * (10 - i) for i in range(9))
    resto = (soma * 10) % 11
    digito_1 = 0 if resto >= 10 else resto

    if digito_1 != int(digitos[9]):
        return None

    # Cálculo do segundo dígito verificador
    soma = sum(int(digitos[i]) * (11 - i) for i in range(10))
    resto = (soma * 10) % 11
    digito_2 = 0 if resto >= 10 else resto

    if digito_2 != int(digitos[10]):
        return None

    # Retorna o CPF formatado
    return f"{digitos[:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:]}"
