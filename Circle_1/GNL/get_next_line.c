/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: slidriss <slidriss@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/01/02 19:05:47 by slidriss          #+#    #+#             */
/*   Updated: 2026/01/02 21:25:18 by slidriss         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

char	*read_into_left(int fd, char *left)
{
	char	buffer[BUFFER_SIZE + 1];
	int		readed;

	readed = read(fd, buffer, BUFFER_SIZE);
	while (readed > 0)
	{
		buffer[readed] = '\0';
		left = ft_strjoin(left, buffer, readed);
		if (!left)
			return (NULL);
		if (ft_strchr(left, '\n') != -1)
			break ;
		readed = read(fd, buffer, BUFFER_SIZE);
	}
	return (left);
}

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

static char	*free_and_null(char **ptr)
{
	if (*ptr)
	{
		free(*ptr);
		*ptr = NULL;
	}
	return (NULL);
}

char	*get_next_line(int fd)
{
	static char	*left;
	char		*buffer;
	int			readed;

	if (fd < 0 || BUFFER_SIZE <= 0)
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
			return (free_and_null(&buffer));
	}
	free(buffer);
	if (!left || *left == '\0')
		return (free_and_null(&left));
	return (create_left_line(&left));
}
