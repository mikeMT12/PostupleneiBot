from abc import ABC, abstractmethod


class BaseParser(ABC):

    def __init__(
        self,
        url: str,
        applicant_id: str,
    ):
        self.url = url
        self.applicant_id = applicant_id


    @abstractmethod
    async def parse_position(self) -> int | None:
        pass