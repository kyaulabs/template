module.exports = {
	extends: ['@commitlint/config-conventional'],
	rules: {
		'type-enum': [2, 'always', ['build', 'feat', 'patch', 'fix', 'docs', 'perf', 'refactor', 'revert', 'style', 'test', 'ci', 'chore', 'ignore']],
	}
}
