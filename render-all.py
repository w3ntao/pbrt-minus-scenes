import argparse
import datetime
import os
import subprocess

from termcolor import colored

dir_path = os.path.dirname(os.path.realpath(__file__))

pbrt_exe = "~/Dropbox/infinite-loop/pbrt-minus/build/pbrt-minus"

cornell_box_scenes = [
    "cornell-box/cornell-box-specular.pbrt",
    "cornell-box/cornell-box-specular-volume.pbrt",
    "cornell-box/cornell-box-silver.pbrt",
]

simple_scenes = [
    "material-testball/volumetric-sequance.pbrt",
    "killeroos/killeroo-gold.pbrt",
    "killeroos/killeroo-coated-gold.pbrt",
    "lte-orb/lte-orb-rough-glass.pbrt",
    "lte-orb/lte-orb-silver.pbrt",
    "crown/crown.pbrt",
    "pbrt-book/book.pbrt",
    "ganesha/ganesha.pbrt",
    "ganesha/ganesha-coated-gold.pbrt",
    "veach-mis/veach-mis-colorized.pbrt",
    "veach-ajar/veach-ajar.pbrt",
]


quality_scenes = [
    "material-testball/material-testball-sequence.pbrt",
    "material-testball/volumetric-sequance.pbrt",
    "veach-ajar/veach-ajar.pbrt",
    "volumetric-caustic/volumetric-caustic.pbrt",
    "caustic-glass/caustic-glass-v4.pbrt",
    "bathroom/bathroom.pbrt",
    "bathroom2/bathroom2.pbrt",
    "living-room/living-room.pbrt",
    "staircase/staircase.pbrt",
    "staircase2/staircase2.pbrt",
    "ganesha/ganesha.pbrt",
    "ganesha/ganesha-coated-gold.pbrt",
    "bmw-m6/bmw-m6.pbrt",
    "chopper-titan/chopper-titan-v4.pbrt",
    "material-testball/material-testball.pbrt",
    "material-testball/material-testball-sequence.pbrt",
    "bathroom/bathroom.pbrt",
    "bathroom2/bathroom2.pbrt",
    "living-room/living-room.pbrt",
    "staircase/staircase.pbrt",
    "staircase2/staircase2.pbrt",
    "transparent-machines/frame542.pbrt",
    "transparent-machines/frame675.pbrt",
    "transparent-machines/frame812.pbrt",
    "transparent-machines/frame888.pbrt",
    "transparent-machines/frame1266.pbrt",
    "zero-day/frame25.pbrt",
    "zero-day/frame35.pbrt",
    "zero-day/frame52.pbrt",
    "zero-day/frame85.pbrt",
    "zero-day/frame120.pbrt",
    "zero-day/frame180.pbrt",
    "zero-day/frame210.pbrt",
    "zero-day/frame300.pbrt",
]

poster_scenes = [
    "zero-day/frame300.pbrt",
    "pbrt-book/book.pbrt",
    "bathroom/bathroom.pbrt",
    "staircase/staircase.pbrt",
    "material-testball/material-testball-sequence.pbrt",
    "caustic-glass/caustic-glass-v4.pbrt",
    "volumetric-caustic/volumetric-caustic.pbrt",
    "living-room/living-room.pbrt",
    "chopper-titan/chopper-titan-v4.pbrt",
    "bmw-m6/bmw-m6.pbrt",
    "transparent-machines/frame675.pbrt",
]

zero_day = [
    "zero-day/frame25.pbrt",
    "zero-day/frame35.pbrt",
    "zero-day/frame52.pbrt",
    "zero-day/frame85.pbrt",
    "zero-day/frame120.pbrt",
    "zero-day/frame180.pbrt",
    "zero-day/frame210.pbrt",
    "zero-day/frame300.pbrt",
]

transparent_machines = [
    "transparent-machines/frame675.pbrt",
    "transparent-machines/frame542.pbrt",
    "transparent-machines/frame812.pbrt",
    "transparent-machines/frame888.pbrt",
    "transparent-machines/frame1266.pbrt",
]


def bash(command):
    return subprocess.call([command], shell=True)


def get_current_time():
    # print(datetime.datetime.now().strftime("%Y-%m-%d-%H-%M"))
    # print(datetime.datetime.now().strftime("%Y-%B-%d-%H-%M"))
    # return datetime.datetime.now().strftime("%d-%H-%M")
    return datetime.datetime.now().strftime("%m-%d-%H-%M")


def get_today_date():
    return datetime.datetime.now().strftime("%m-%d")


def regular_render():
    spp = 1024

    folder = f"render-regular-{spp}"
    bash("mkdir -p {}".format(folder))

    os.chdir(folder)
    for scene_file in temp_scenes:
        print("{}: rendering {}".format(folder, scene_file))

        output = os.path.basename(scene_file).replace(".pbrt", "-{}.png".format(spp))

        command = "{} ../{} --spp {} --outfile {}".format(
            pbrt_exe, scene_file, spp, output
        )

        if bash(command) != 0:
            raise Exception("\n\n fail rendering {}\n\n".format(scene_file))

        print("\n")

    print("\n\nout folder: {}".format(colored(folder, "green")))


def debug_run():
    # scene_file = "ganesha/ganesha.pbrt"
    # scene_file = "ganesha/ganesha-coated-gold.pbrt"
    # scene_file = "bmw-m6/bmw-m6.pbrt"
    # scene_file = "cornell-box/cornell-box-specular.pbrt"
    # scene_file = "cornell-box/cornell-box-environment-map.pbrt"
    # scene_file = "crown/crown.pbrt"
    # scene_file = "killeroos/killeroo-simple.pbrt"
    # scene_file = "veach-mis/veach-mis-colorized.pbrt"
    # scene_file = "veach-ajar/veach-ajar.pbrt"
    # scene_file = "caustic-glass/caustic-glass-v4.pbrt"

    # scene_file = "caustic-glass/debug-dielectric.pbrt"
    # scene_file = "caustic-glass/debug-dielectric-with-glass.pbrt"

    # scene_file = "killeroos/killeroo-dielectric.pbrt"
    # scene_file = "killeroos/killeroo-gold.pbrt"
    # scene_file = "killeroos/debug-dielectric.pbrt"

    # scene_file = "lte-orb/lte-orb-silver.pbrt"

    # scene_file = "material-testball/material-testball-sequence.pbrt"

    # scene_file = "transparent-machines/frame675.pbrt"

    scene_file = "ganesha/ganesha.pbrt"

    folder = "render-debug-{}".format(get_current_time())
    bash("mkdir -p {}".format(folder))

    os.chdir(folder)

    for exp in range(0, 10):
        spp = 2**exp

        output = os.path.basename(scene_file).replace(".pbrt", "-{}.png".format(spp))

        command = "{} ../{} --spp {} --outfile {}".format(
            pbrt_exe, scene_file, spp, output
        )

        print("{}: rendering {}".format(folder, scene_file))

        if bash(command) != 0:
            raise Exception("\n\n fail rendering {}\n\n".format(scene_file))
        print("\n")

    print("\n\nout folder: {}".format(colored(folder, "green")))


def quality_render():
    spp = 25

    folder = f"render-quality-{spp}"

    bash("mkdir -p {}".format(folder))

    os.chdir(folder)
    for scene_file in quality_scenes:
        output = os.path.basename(scene_file).replace(".pbrt", "-{}.png".format(spp))
        command = "{} ../{} --spp {} --outfile {}".format(
            pbrt_exe, scene_file, spp, output
        )

        print("{}: rendering {}".format(folder, scene_file))

        if bash(command) != 0:
            raise Exception("\n\n fail rendering {}\n\n".format(scene_file))
        print("\n")

    print("\n\nout folder: {}".format(colored(folder, "green")))


def poster_render():
    spp = 64
    folder = f"render-poster-{spp}"

    bash("mkdir -p {}".format(folder))

    os.chdir(folder)
    for scene_file in poster_scenes + quality_scenes:
        # for scene_file in transparent_machines:

        output = os.path.basename(scene_file).replace(".pbrt", "-{}.png".format(spp))

        if os.path.isfile(output):
            text = "{}: skip rendering {}".format(
                colored("WARNING", "yellow"),
                colored(scene_file, "red"),
            )
            print(text)
            continue

        command = "{} ../{} --spp {} --outfile {}".format(
            pbrt_exe, scene_file, spp, output
        )

        print("{}: rendering {}".format(folder, scene_file))

        if bash(command) != 0:
            raise Exception("\n\n fail rendering {}\n\n".format(scene_file))
        print("\n")

    print("\n\nout folder: {}".format(colored(folder, "green")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog=os.path.basename(__file__), description="a helper script for pbrt-minus"
    )

    parser.add_argument("--regular", default=False, action="store_true")  # on/off flag

    parser.add_argument("--debug", default=False, action="store_true")  # on/off flag

    parser.add_argument("--quality", default=False, action="store_true")  # on/off flag

    parser.add_argument("--poster", default=False, action="store_true")  # on/off flag

    current_path = os.getcwd()

    args = parser.parse_args()

    names = [name for name, enabled in vars(args).items() if enabled]
    mode = names[0]

    if args.regular:
        regular_render()

    elif args.debug:
        debug_run()

    elif args.quality:
        quality_render()

    elif args.poster:
        poster_render()

    else:
        raise Exception("unknown mode: {}".format(mode))
