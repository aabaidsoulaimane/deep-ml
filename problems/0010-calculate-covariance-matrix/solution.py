def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    n_features = len(vectors)
    n_obs = len(vectors[0])

    # 1. Calculate the mean for each feature
    means = [sum(feature) / n_obs for feature in vectors]

    # 2. Initialize an n_features x n_features matrix of zeros
    cov_matrix = [[0.0] * n_features for _ in range(n_features)]

    # 3. Compute cov(i, j) for every pair of features
    for i in range(n_features):
        for j in range(n_features):
            total = 0.0
            for k in range(n_obs):
                total += (vectors[i][k] - means[i]) * (vectors[j][k] - means[j])
            cov_matrix[i][j] = total / (n_obs - 1)

    return cov_matrix