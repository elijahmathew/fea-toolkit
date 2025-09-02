
% Cantilever beam with end load P: deflection plot
E = 200e9;   % Pa
I = 8.333e-6; % m^4
L = 2.0;     % m
P = 1000;    % N
x = linspace(0, L, 200);
y = P .* x.^2 .* (3*L - x) ./ (6*E*I);
plot(x, y);
xlabel('x [m]'); ylabel('deflection [m]'); title('Cantilever beam (end load)');
grid on;
