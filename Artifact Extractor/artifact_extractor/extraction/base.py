from abc import ABC, abstractmethod
class ArtifactExtractor(ABC):
    @abstractmethod
    def name(self): ...
