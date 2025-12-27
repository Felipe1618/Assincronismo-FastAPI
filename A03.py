import asyncio

# coroutine
async def say_hello(name):
    print(f'{name} is starting')
    await asyncio.sleep(2)  # simula IO
    print(f'{name} says hello')

# coroutine
async def main():
    await asyncio.gather(
        say_hello('Lhama'),
        say_hello('Felipe')
    )


asyncio.run(main())