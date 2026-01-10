
def calculate_confidence(search_score, search_type):

    
    if search_type == "Semantic (FAISS)":
        if search_score >= 0.8:
            confidence_level = "High"
        
        elif search_score >= 0.6:
            confidence_level = "Medium"
        
        else:
            confidence_level = "Low"
    
    else:
        
        if search_score >= 10:
            confidence_level = "High"
        
        elif search_score >= 5:
            confidence_level = "Medium"
        

        #         if search_score >= 10://
        #     confidence_level = "High"
        
        # elif search_score >= 5:
        #     confidence_level = "Medium"
        







        else:
            confidence_level = "Low"
    
    return confidence_level


def format_search_message(results_list, first_result_confidence):

    
    if len(results_list) == 0:
        message = "il n'ya pas des resultas pour cette requette"
    
    elif first_result_confidence == "Low":
        message ="resulta trouver avec des faible confiance essayer de refeormuler votre requette"
    
    else:
        message = "Résultats trouvés avec succès"
    
    return message