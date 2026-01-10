def calculate_confidence(score: float, search_type: str) -> str:

    if search_type == "Semantic (FAISS)":
        if score >= 0.8:
            return "High"
        elif score >= 0.6:
            return "Medium"
        else:
            return "Low"
    else:  
        if score >= 10:
            return "High"
        elif score >= 5:
            return "Medium"
        else:
            return "Low"


def format_search_message(results: list, first_confidence: str) -> str:
    """
    Génère un message approprié basé sur les résultats de recherche
    
    Args:
        results: Liste des résultats
        first_confidence: Niveau de confiance du premier résultat
    
    Returns:
        str: Message informatif pour l'utilisateur
    """
    if not results:
        return "Aucun résultat trouvé pour cette requête"
    elif first_confidence == "Low":
        return "Résultats trouvés mais avec une faible confiance. Essayez de reformuler."
    else:
        return "Résultats trouvés avec succès"