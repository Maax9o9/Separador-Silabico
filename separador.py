

VF = ["a", "e", "o", "á", "é", "ó"]
VD = ["i", "u", "í", "ú"]
DIGRAFOS = ["ch", "ll", "rr"]
GRUPOS_CONSONANTICOS = ["pr","br","tr","dr","cr","gr","fr","fl","cl","gl","pl"]

def es_palabra_valida(palabra):
    """Verifica que la palabra solo contenga letras (sin números ni caracteres especiales)"""
    return palabra.isalpha()

def tipo_letra(c):
    if c.lower() in VF:
        return "VF"
    if c.lower() in VD:
        return "VD"
    return "C"

def separar_silabas(palabra):
    # Validar que la palabra solo contenga letras
    if not es_palabra_valida(palabra):
        return None
    
    palabra = palabra.lower()
    silabas = []
    i = 0

    while i < len(palabra):
        silaba = ""

        # 1. Agregar consonantes iniciales
        while i < len(palabra) and tipo_letra(palabra[i]) == "C":
            silaba += palabra[i]
            i += 1

        # 2. Agregar núcleo vocálico
        if i < len(palabra) and tipo_letra(palabra[i]) in ["VF", "VD"]:
            silaba += palabra[i]
            primera_vocal = palabra[i]
            i += 1

            # Agregar vocales adicionales (diptongos/hiatos)
            while i < len(palabra) and tipo_letra(palabra[i]) in ["VF", "VD"]:
                segunda_vocal = palabra[i]

                # Hiato: VF+VF
                if primera_vocal in VF and segunda_vocal in VF:
                    break
                # Hiato: cualquier vocal acentuada
                if primera_vocal in ["á", "é", "í", "ó", "ú"] or segunda_vocal in ["á", "é", "í", "ó", "ú"]:
                    break

                # Diptongo: se añade a la sílaba actual
                silaba += segunda_vocal
                primera_vocal = segunda_vocal
                i += 1

        # 3. Procesar consonantes finales
        if i < len(palabra):
            consonantes_count = 0
            j = i
            while j < len(palabra) and tipo_letra(palabra[j]) == "C":
                consonantes_count += 1
                j += 1

            # Si no hay vocal después, es final de palabra
            if j >= len(palabra):
                while i < len(palabra):
                    silaba += palabra[i]
                    i += 1
            # Si hay consonante(s) y vocal después
            elif consonantes_count > 0:
                # Una consonante: va a siguiente sílaba
                if consonantes_count == 1:
                    pass
                # Dos o más consonantes
                else:
                    grupo = palabra[i:i+2]
                    # Grupo consonántico (br, pr, tr, etc.): ambas van a siguiente
                    if grupo in GRUPOS_CONSONANTICOS:
                        pass
                    # Dígrafo doble (rr, ll, nn, ch): ambas van a siguiente sílaba
                    elif grupo in ["rr", "ll", "nn", "ch"]:
                        pass
                    # Otras combinaciones: primera cierra
                    else:
                        silaba += palabra[i]
                        i += 1

        if silaba:
            silabas.append(silaba)

    return "-".join(silabas)
