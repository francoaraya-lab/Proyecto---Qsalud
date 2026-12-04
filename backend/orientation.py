def evaluar_consulta(texto:str) -> dict[str, str]:
        texto_normalizado = texto.lower()   
        alerta_alta = ["pecho", "opresion", "opresión", "falta de aire", "ahogo", "desmayo"]
        alerta_media = ["fiebre", "vomito", "vómito", "dolor fuerte"]
        
        resumen = f"Consulta recibida: {texto[:80]}"
        if any(termino in texto_normalizado for termino in alerta_alta):  
              nivel_urgencia = "alta"
              recomendacion = (
            "Se detectaron señales de alerta. Acude a un servicio de urgencias "
            "o busca atención médica inmediata.")
        elif any(termino in texto_normalizado for termino in alerta_media):
               nivel_urgencia = "media"
               recomendacion = ("Se detectaron síntomas que conviene evaluar pronto. Programa una "
            "consulta médica y vigila si empeoran.")
        else: 
                nivel_urgencia = "baja"
                recomendacion = (
            "Orientación inicial registrada. Si presentas síntomas graves o de "
            "alarma, acude a urgencias."
        )
        return{
                "resumen":resumen,
                "nivel_urgencia": nivel_urgencia,
                "recomendacion": recomendacion,
        }