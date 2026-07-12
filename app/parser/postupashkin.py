import aiohttp

from bs4 import BeautifulSoup


class PostupashkinParser:


    async def parse(
        self,
        url: str,
        applicant_id: str,
    ):

        try:

            async with aiohttp.ClientSession() as session:

                async with session.get(
                    url,
                    timeout=20
                ) as response:

                    html = await response.text()


        except Exception:

            return None



        soup = BeautifulSoup(
            html,
            "html.parser"
        )


        title = soup.find(
            "h1"
        )


        if title:

            full_title = title.get_text(
                " ",
                strip=True
            )

        else:

            full_title = "Неизвестное направление"



        university = self.extract_university(
            soup
        )


        direction = full_title.replace(
            "Конкурсный список:",
            ""
        ).strip()



        rows = soup.find_all(
            "tr",
            class_="rcons"
        )


        for row in rows:


            columns = row.find_all(
                "td"
            )


            if len(columns) < 2:

                continue



            application_number = columns[1].get_text(
                strip=True
            )


            if application_number == str(applicant_id):


                place = columns[0].find(
                    "span",
                    class_="pnum"
                )


                if place:

                    position = int(
                        place.get_text(strip=True)
                    )

                else:

                    position = None



                return {
                    "university": university,
                    "direction": direction,
                    "position": position,
                }



        return None



    def extract_university(
        self,
        soup
    ):

        # пока заглушка.
        # разные страницы postupashkin
        # могут иметь разную структуру

        return "Неизвестный вуз"