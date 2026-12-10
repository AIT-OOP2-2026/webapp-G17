from peewee import SqliteDatabase

from models import MODELS, User


def test_ユーザーを保存すると名前と年齢で取得できる():
    test_db = SqliteDatabase(":memory:")

    with test_db.bind_ctx(MODELS):
        test_db.create_tables(MODELS)

        User.create(name="Alice", age=20)

        user = User.get(User.name == "Alice")
        assert user.age == 20
