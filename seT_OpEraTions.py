from typing import Any, Iterable

class oRbiTCaLc_seTOpS_CustomSet:
    def __init__(self, initial_elements: Iterable = None) -> None:
        self._elements = {} 
        if initial_elements:
            for element in initial_elements:
                self.add(element)

    def __iter__(self): 
        return iter(self._elements.keys())
    
    def __len__(self) -> int: 
        return len(self._elements)
    
    def __contains__(self, element: Any) -> bool: 
        return element in self._elements
    
    def add(self, element: Any) -> None: 
        self._elements[element] = True
    
    def remove(self, element: Any) -> None: 
        if element in self._elements:
            del self._elements[element]
    
    @property
    def elements_list(self): 
        return list(self._elements.keys())
    
    def __add__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> 'oRbiTCaLc_seTOpS_CustomSet':
        result = oRbiTCaLc_seTOpS_CustomSet(self.elements_list)
        for elem in other:
            result.add(elem)
        return result
    
    def __sub__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> 'oRbiTCaLc_seTOpS_CustomSet':
        result = oRbiTCaLc_seTOpS_CustomSet(self.elements_list)
        for elem in other:
            if elem in result:
                result.remove(elem)
        return result
    
    def __and__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> 'oRbiTCaLc_seTOpS_CustomSet':
        result = oRbiTCaLc_seTOpS_CustomSet()
        for elem in self:
            if elem in other:
                result.add(elem)
        return result
    
    def __xor__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> 'oRbiTCaLc_seTOpS_CustomSet':
        result = (self - other) + (other - self)
        return result
    
    def __le__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> bool:
        for elem in self:
            if elem not in other:
                return False
        return True
    
    def __ge__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> bool:
        return other <= self
    
    def __eq__(self, other: 'oRbiTCaLc_seTOpS_CustomSet') -> bool:
        return len(self) == len(other) and all(elem in other for elem in self)