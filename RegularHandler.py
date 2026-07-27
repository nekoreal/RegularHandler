from typing import Callable
from functools import wraps
import re

class RegularHandler():

    def __init__(
            self,
            regular:str,
            func:Callable,
            priority:int = 0,
            stopOthers:bool=True
            ):

        self.priority = priority
        self.func = func
        self.regular = re.compile(regular)
        self.stopOthers=stopOthers

    def trigger(self,
                *args,
                **kwargs
                ):

        return self.func(*args,**kwargs)

    def __eq__(
            self, 
            other:object
            ):

        return self.priority == other.priority

    def __ne__(
            self,
            other:object
            ):

        return self.priority != other.priority

    def __lt__(
            self,
            other:object
            ):

        return self.priority < other.priority

    def __gt__(
            self, 
            other:object
            ):

        return self.priority > other.priority

    def __le__(
                self,
                other:object
                ):
    
            return self.priority <= other.priority
    
    def __ge__(
            self, 
            other:object
            ):

        return self.priority >= other.priority


class RegularsHandlers():

    def __init__(self):

        self.Handlers:list[RegularHandler] = []

    def Handle(self,
               string:str,
               *args,
               **kwargs
               ):
        #self.Handlers.sort( key=lambda Handler: Handler.priority, reverse=True ) по желанию, если есть риск, что будет не отсортированный handler
        string=string.lower() 
 
        for RegHandler in self.Handlers:
            matchres = RegHandler.regular.fullmatch(string=string)
            if matchres:
                RegHandler.trigger(matchres, *args, **kwargs)
                if RegHandler.stopOthers:
                    break


    def createRegHandler(self,
                      regular:str,
                      priority:int=0,
                      stopOthers:bool=True
                      ):
        def wrapper(func:Callable):
            self.Handlers.append(
                RegularHandler(
                    regular=regular,
                    func=func,
                    priority=priority,
                    stopOthers=stopOthers
                )
            )
            self.Handlers.sort( key=lambda Handler: Handler.priority, reverse=True )
            return func
        return wrapper