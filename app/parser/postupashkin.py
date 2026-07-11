import aiohttp
from bs4 import BeautifulSoup

from app.parser.base import BaseParser


class PostupashkinParser(BaseParser):

    async def parse_position(self):

        async with aiohttp.ClientSession() as session:

            async with session.get(
                self.url
            ) as response:

                html = await response.text()


        soup = BeautifulSoup(
            html,
            "html.parser"
        )


        title = self.parse_title(
            soup
        )


        rows = soup.find_all(
            "tr",
            class_="rcons"
        )


        for row in rows:

            place = row.get(
                "data-place"
            )


            columns = row.find_all(
                "td"
            )


            if len(columns) < 2:
                continue


            application_number = (
                columns[1]
                .get_text(strip=True)
            )


            if application_number == self.applicant_id:

                return {
                    "position": int(place),
                    "title": title,
                }


        return {
            "position": None,
            "title": title,
        }


    def parse_title(
        self,
        soup: BeautifulSoup
    ):

        heading = soup.find(
            "h1"
        )


        if not heading:
            return "Название не найдено"


        title = heading.get_text(
            " ",
            strip=True
        )


        title = title.replace(
            "Конкурсный список:",
            ""
        )


        return title.strip()