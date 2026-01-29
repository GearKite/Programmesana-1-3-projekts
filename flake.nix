{
  description = "Description for the project";

  inputs = {
    flake-parts.url = "github:hercules-ci/flake-parts";
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    pyproject-nix.url = "github:pyproject-nix/pyproject.nix";
  };

  outputs =
    inputs@{ flake-parts, pyproject-nix, ... }:
    flake-parts.lib.mkFlake { inherit inputs; } {
      imports = [ ];
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
        "x86_64-darwin"
      ];
      perSystem =
        { pkgs, ... }:
        let
          project = pyproject-nix.lib.project.loadRequirementsTxt { projectRoot = ./src; };
          python = pkgs.python314;
          pythonEnv =
            assert project.validators.validateVersionConstraints { inherit python; } == { };
            (python.withPackages (project.renderers.withPackages { inherit python; }));
        in
        {
          devShells.default = pkgs.mkShell {
            packages = [
              pythonEnv
            ];

            shellHook = ''
              echo "`python --version`"
            '';
          };
        };
      flake = { };
    };
}
