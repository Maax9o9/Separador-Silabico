

VF = ["a", "e", "o", "á", "é", "ó"]
VD = ["i", "u", "í", "ú"]
DIGRAFOS = ["ch", "ll", "rr"]
GRUPOS_CONSONANTICOS = ["pr","br","tr","dr","cr","gr","fr","fl","cl","gl","pl"]

def tipo_letra(c):
    if c.lower() in VF:
        return "VF"
    if c.lower() in VD:
        return "VD"
    return "C"

def separar_silabas(palabra):
    palabra = palabra.lower()
    silabas = []
    i = 0

    while i < len(palabra):
        # Detectar dígrafos
        if i + 1 < len(palabra) and palabra[i:i+2] in DIGRAFOS:
            actual = palabra[i:i+2]
            silabas.append(actual)
            i += 2
            continue

        silabas.append(palabra[i])
        i += 1

    # Segunda pasada aplicando reglas
    resultado = []
    i = 0

    while i < len(silabas):
        s = silabas[i]

        # Reglas VV → Diptongo o Hiato
        if i + 1 < len(silabas) and tipo_letra(s) in ["VF","VD"] and tipo_letra(silabas[i+1]) in ["VF","VD"]:
            v1, v2 = s, silabas[i+1]

            # Hiato: VF+VF o VD acentuada
            if (v1 in VF and v2 in VF) or ("í" in (v1+v2)) or ("ú" in (v1+v2)):
                resultado.append(v1 + "-")
                i += 1
            else:
                resultado.append(v1 + v2 + "-")
                i += 2
            continue

        # Regla V C V → la C se pasa a la vocal derecha
        if (i + 2 < len(silabas)
            and tipo_letra(s) in ["VF","VD"]
            and tipo_letra(silabas[i+1]) == "C"
            and tipo_letra(silabas[i+2]) in ["VF","VD"]):

            resultado.append(s + "-")
            resultado.append(silabas[i+1])
            i += 2
            continue

        # Consonantes CCV
        if (i + 2 < len(silabas)
            and tipo_letra(s) == "C"
            and tipo_letra(silabas[i+1]) == "C"
            and tipo_letra(silabas[i+2]) in ["VF","VD"]):

            grupo = s + silabas[i+1]
            if grupo in GRUPOS_CONSONANTICOS:
                resultado.append(grupo + "-")
            else:
                resultado.append(s + "-")
                resultado.append(silabas[i+1])
            i += 2
            continue

        resultado.append(s)
        i += 1

    # Unir resultado final
    final = "".join(resultado)

    # Limpieza final
    if final.endswith("-"):
        final = final[:-1]

    return final
