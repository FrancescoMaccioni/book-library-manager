from library import Library
import cli


if __name__ == "__main__":
    result = cli.prepare_library_from_cli()
    if result is not None:
        library, lib_path = result[0], result[1]
        cli.menu(library, lib_path)