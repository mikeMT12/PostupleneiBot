import asyncio

from app.parser.postupashkin import PostupashkinParser


async def main():

    parser = PostupashkinParser(
        url="https://www.postupashkin.ru/catalog/itmo/priem-2026/list/105354",
        applicant_id="1153495"
    )


    position = await parser.parse_position()


    print(
        "POSITION:",
        position
    )


asyncio.run(main())