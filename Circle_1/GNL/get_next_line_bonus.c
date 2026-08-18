/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line_bonus.c                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/01/02 20:47:24 by slidriss          #+#    #+#             */
/*   Updated: 2026/01/02 21:06:34 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line_bonus.h"

char	*create_left_line(char **left)
{
	int		i;
	char	*line;
	char	*new_left;

	if (!left || !*left)
		return (NULL);
	i = ft_strchr(*left, '\n');
	if (i == -1)
	{
		line = ft_strdup(*left);
		free(*left);
		*left = NULL;
		return (line);
	}
	line = ft_substr(*left, 0, i + 1);
	new_left = ft_substr(*left, i + 1, ft_strlen(*left) - (i + 1));
	free(*left);
	*left = new_left;
	return (line);
}

static char	*read_into_left(int fd, char *left)
{
	char	*buffer;
	int		readed;

	if (!left)
		left = ft_strdup("");
	if (!left)
		return (NULL);
	buffer = malloc(BUFFER_SIZE + 1);
	if (!buffer)
		return (NULL);
	while (ft_strchr(left, '\n') == -1)
	{
		readed = read(fd, buffer, BUFFER_SIZE);
		if (readed <= 0)
			break ;
		buffer[readed] = '\0';
		left = ft_strjoin(left, buffer, readed);
		if (!left)
		{
			free(buffer);
			return (NULL);
		}
	}
	free(buffer);
	return (left);
}

char	*get_next_line(int fd)
{
	static char	*left[MAX_FD];

	if (fd < 0 || fd >= MAX_FD || BUFFER_SIZE <= 0)
		return (NULL);
	left[fd] = read_into_left(fd, left[fd]);
	if (!left[fd] || *left[fd] == '\0')
	{
		if (left[fd])
		{
			free(left[fd]);
			left[fd] = NULL;
		}
		return (NULL);
	}
	return (create_left_line(&left[fd]));
}
