# nix/overlays.nix — Expose pkgs.daedalus-agent for external NixOS configs
{ inputs, ... }:
{
  flake.overlays.default = final: _: {
    daedalus-agent = final.callPackage ./daedalus-agent.nix {
      inherit (inputs) uv2nix pyproject-nix pyproject-build-systems;
      npm-lockfile-fix = inputs.npm-lockfile-fix.packages.${final.stdenv.hostPlatform.system}.default;
      rev = inputs.self.rev or null;
    };
  };
}
