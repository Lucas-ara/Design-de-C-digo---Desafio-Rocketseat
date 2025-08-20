"""Seguindo exemplo dado pelo instrutor nesse módulo, adicione uma nova rota que retorne a média entre uma lista de números fornecida em uma requisição POST. """
from flask import request as FlaskRequest
from typing import Dict, List


class Calculator4:

    def calculate(self, request: FlaskRequest): #type: ignore
        body = request.json or {}
        input_data = self.__validate_body(body)
        calculate_media = self.__calculate_media(input_data)
        return self.__format_response(calculate_media)




    def __validate_body(self, body: Dict) -> float: 
        if "numbers" not in body:
            raise Exception ('Body mal-formatado')
        
        input_data = body['numbers']
        if not isinstance(input_data, list):
            raise Exception("'numbers' deve ser uma lista")
        
        return [float (n) for n in input_data]
    

    def __calculate_media(self, numbers:List[float]) -> float:
        if not numbers:
            raise Exception("Lista vazia, não é possível calcular a média")
        return sum(numbers) / len(numbers)
    

    def __format_response(self, media : float) -> Dict:
        return {
            "data": {
                "calculator": 4,
                "result": media,
                "success": True
            }
        }
    
  
