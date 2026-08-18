/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line_utils.c                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/01/02 19:06:30 by slidriss          #+#    #+#             */
/*   Updated: 2026/01/02 21:05:12 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

int	ft_strchr(char *s, int c)
{
	int	i;

	if (!s)
		return (-1);
	i = 0;
	while (s[i])
	{
		if (s[i] == c)
			return (i);
		i++;
	}
	if (c == '\0')
		return (i);
	return (-1);
}

int	ft_strlen(char *s)
{
	int	i;

	if (!s)
		return (0);
	i = 0;
	while (s[i])
		i++;
	return (i);
}

char	*ft_strdup(char *s)
{
	int		size;
	char	*dup;
	int		i;

	if (!s)
		return (NULL);
	size = ft_strlen(s);
	dup = malloc(size + 1);
	if (!dup)
		return (NULL);
	i = 0;
	while (i < size)
	{
		dup[i] = s[i];
		i++;
	}
	dup[i] = '\0';
	return (dup);
}

char	*ft_substr(char *s, unsigned int start, size_t len)
{
	char	*sub;
	size_t	s_len;
	size_t	i;

	if (!s)
		return (NULL);
	s_len = ft_strlen(s);
	if ((size_t)start >= s_len)
		return (ft_strdup(""));
	if (len > s_len - start)
		len = s_len - start;
	sub = malloc(len + 1);
	if (!sub)
		return (NULL);
	i = 0;
	while (i < len)
	{
		sub[i] = s[start + i];
		i++;
	}
	sub[i] = '\0';
	return (sub);
}

char	*ft_strjoin(char *s1, char *s2, int len_s2)
{
	char	*new;
	int		len_s1;
	int		i;

	if (!s1)
		s1 = ft_strdup("");
	len_s1 = ft_strlen(s1);
	new = malloc(len_s1 + len_s2 + 1);
	if (!new)
	{
		free(s1);
		return (NULL);
	}
	i = -1;
	while (++i < len_s1)
		new[i] = s1[i];
	i = -1;
	while (++i < len_s2)
		new[len_s1 + i] = s2[i];
	new[len_s1 + len_s2] = '\0';
	free(s1);
	return (new);
}
