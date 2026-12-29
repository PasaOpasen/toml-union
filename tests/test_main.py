
import os

from toml_union import toml_union_process, read_toml

CUR_DIR = os.path.dirname(__file__)
PROJECT_DIR = os.path.dirname(CUR_DIR)


def test_poetry_packages(tmp_path):
    first = tmp_path / 'first.toml'
    second = tmp_path / 'second.toml'
    result = tmp_path / 'merged.toml'
    first.write_text('[tool.poetry]\npackages = [{include = "app", from = "src"}]\n')
    second.write_text(
        '[tool.poetry]\npackages = [{include = "app", from = "src"}, {include = "extras/**/*.py"}]\n'
    )

    toml_union_process(files=[first, second], outfile=result)

    assert read_toml(result)['tool']['poetry']['packages'] == [
        {'include': 'app', 'from': 'src'},
        {'include': 'extras/**/*.py'},
    ]


def test_1():

    result = os.path.join(PROJECT_DIR, 'tmp', 'test1.toml')

    toml_union_process(
        files=os.path.join(CUR_DIR, 'input', 'test_1'),
        outfile=result,
        remove_fields=[
            'build-system',
            'tool.poetry.version'
        ],
        overrides={
            'tool.poetry.description': 'overridden'
        },
        overrides_on_conflicts={
            'tool.poetry.authors': 'conflict author',
            'tool.poetry.dependencies.torch.source': 'no conflict, will not be overriden'
        }
    )

    d1 = read_toml(result)
    d2 = read_toml(os.path.join(CUR_DIR, 'output', 'test_1', 'test1.toml'))

    assert d1 == d2


def test_2():
    result = os.path.join(PROJECT_DIR, 'tmp', 'test2.toml')

    toml_union_process(
        files=os.path.join(CUR_DIR, 'input', 'test_2'),
        outfile=result,
    )

    d1 = read_toml(result)
    d2 = read_toml(os.path.join(CUR_DIR, 'output', 'test_2', 'test2.toml'))

    assert d1 == d2


def test_3():
    result = os.path.join(PROJECT_DIR, 'tmp', 'test3.toml')

    toml_union_process(
        files=[
            os.path.join(CUR_DIR, 'input', 'test_3')
        ],
        outfile=result,
    )

    d1 = read_toml(result)
    d2 = read_toml(os.path.join(CUR_DIR, 'output', 'test_3', 'test3.toml'))

    assert d1 == d2


if __name__ == '__main__':
    test_3()


