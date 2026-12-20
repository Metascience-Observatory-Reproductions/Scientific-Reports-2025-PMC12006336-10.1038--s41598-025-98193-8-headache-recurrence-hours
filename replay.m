% Regenerate Supplementary Table S1 ("Headache recur after MRI scan (h)") of Wang et al.,
% "Structural and functional changes of insula subregions in migraine without aura and their
% relationships with pain perception", Scientific Reports 15: 13342 (2025),
% https://doi.org/10.1038/s41598-025-98193-8, from MATLAB's default random stream.
% Runs in MATLAB and in GNU Octave.
%
%   rng(0);  z = randn(132, 1);
%   hours(subject 001-044) = round(49 + 4.9 * z(89:132))     (1-based; 0-based positions 88-131)
%
% MATLAB: rng(0) is the Mersenne Twister seeded with 5489 (= rng('default')); randn is MATLAB's own.
% Octave's randn is a different algorithm, so there the same Mersenne Twister state
% (mt19937_seed5489_state.txt: 624 words, then a position line) is loaded into
% zig_randn_from_state.m, which rebuilds MATLAB's ziggurat transform.

nz = 132;
if exist('OCTAVE_VERSION', 'builtin')
  z = zig_randn_from_state(nz, 'mt19937_seed5489_state.txt');
else
  rng('default');
  z = randn(nz, 1);
end
fprintf('first draws: %.4f %.4f %.4f %.4f  (MATLAB: 0.5377 1.8339 -2.2588 0.8622)\n', z(1:4));

D = dlmread('sTable1_headache_recurrence.csv', ',', 1, 0);   % Subject ID, hours
published = D(:, 2);
generated = round(49 + 4.9 * z(89:132));
n_ok = sum(published == generated);
fprintf('subjects 001-044: round(49 + 4.9 * z(89:132))\n');
fprintf('%d of %d cells reproduced.\n', n_ok, numel(published));
